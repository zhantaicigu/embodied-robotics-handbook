"""Offline teaching model, not a robot simulator or a model-performance benchmark."""
from dataclasses import dataclass
from pathlib import Path
import json


@dataclass(frozen=True)
class Command:
    request_id: str
    based_on_version: int
    delta: int


class TeachingExecutor:
    def __init__(self):
        self.position = 0
        self.version = 0
        self.ledger = {}

    def submit(self, command):
        # A repeated logical request is checked before validating current version.
        if command.request_id in self.ledger:
            previous, receipt = self.ledger[command.request_id]
            if command != previous:
                raise ValueError('request_id_conflict')
            return dict(receipt, deduplicated=True)
        if command.based_on_version != self.version:
            raise ValueError('stale_observation')
        self.position += command.delta
        self.version += 1
        receipt = dict(request_id=command.request_id, execution_status='completed',
                       state_version=self.version, position=self.position,
                       deduplicated=False)
        self.ledger[command.request_id] = (command, receipt)
        return receipt


class CancellationGate:
    def __init__(self):
        self.status = 'running'

    def request_cancel(self):
        self.status = 'cancel_requested'

    def confirm_stopped(self):
        self.status = 'cancelled'

    def can_issue_next(self):
        return self.status == 'cancelled'


def goal_verified(receipt, fresh_evidence):
    # Command completion is necessary here, but insufficient for the grasp goal.
    return (receipt['execution_status'] == 'completed'
            and fresh_evidence.get('request_id') == receipt['request_id']
            and fresh_evidence.get('observed_state_version') == receipt['state_version']
            and fresh_evidence.get('object_moves_with_gripper') is True)


def rejects(callable_, reason):
    try:
        callable_()
    except ValueError as error:
        return str(error) == reason
    return False


def run():
    executor = TeachingExecutor()
    command = Command('request-1', 0, 1)
    first = executor.submit(command)
    duplicate = executor.submit(command)
    checks = [
        dict(scenario='duplicate_request', passed=(executor.position == 1
             and duplicate['deduplicated']), evidence={'position': executor.position}),
        dict(scenario='request_id_conflict', passed=rejects(
             lambda: executor.submit(Command('request-1', 0, 2)), 'request_id_conflict')),
        dict(scenario='stale_observation', passed=rejects(
             lambda: executor.submit(Command('request-2', 0, 1)), 'stale_observation')),
        dict(scenario='completed_is_not_goal_success', passed=(
             not goal_verified(first, {'request_id':'request-1', 'observed_state_version':1,
                                      'object_moves_with_gripper':False})
             and goal_verified(first, {'request_id':'request-1', 'observed_state_version':1,
                                      'object_moves_with_gripper':True})
             and not goal_verified(first, {'request_id':'another-request',
                                          'observed_state_version':1,
                                          'object_moves_with_gripper':True})))
    ]
    gate = CancellationGate()
    gate.request_cancel()
    pending_blocks = not gate.can_issue_next()
    gate.confirm_stopped()
    checks.append(dict(scenario='cancel_acknowledgement',
                       passed=pending_blocks and gate.can_issue_next()))
    camera_point = [0.10, 0.10, 0.05]
    translation = [0.30, 0.0, 0.20]
    base_point = [x+t for x, t in zip(camera_point, translation)]
    checks.append(dict(scenario='illustrative_coordinate_transform',
        passed=all(abs(a-b) < 1e-12 for a, b in zip(base_point, [0.40, 0.10, 0.25])),
        evidence={'base_point_m': base_point, 'rotation': 'identity_for_this_example_only'}))
    if not all(item['passed'] for item in checks):
        raise AssertionError(checks)
    result = dict(scope='offline_interface_teaching_only',
                  uses_robot=False, uses_llm=False, checks=checks)
    Path(__file__).with_name('demo_results.json').write_text(
        json.dumps(result, ensure_ascii=False, indent=2), encoding='utf-8')
    print(json.dumps(result, ensure_ascii=False, indent=2))


if __name__ == '__main__':
    run()