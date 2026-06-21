#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.RcsmartCommonAppInfo import RcsmartCommonAppInfo
from alipay.aop.api.domain.TaskRobotAuditFeedbackReq import TaskRobotAuditFeedbackReq
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayFincoreComplianceRcservcenterRcsmartConfirmModel(AlipayModel):
    app_info: Optional[RcsmartCommonAppInfo] = None
    task_robot_audit_feedback_req: Optional[TaskRobotAuditFeedbackReq] = None
