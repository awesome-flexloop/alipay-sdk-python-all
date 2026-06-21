#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.ApmobileDetectItemProblemDTO import ApmobileDetectItemProblemDTO
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class ApmobileAppPermissionReportSummaryDTO(AlipayModel):
    detect_item_evaluate_num: Optional[str] = None
    detect_item_fail_num: Optional[str] = None
    detect_item_pass_num: Optional[str] = None
    detect_item_problem_dtos: Optional[List[ApmobileDetectItemProblemDTO]] = None
    detect_item_sum: Optional[str] = None
    detect_item_type_problem_sum: Optional[str] = None
    detect_item_type_sum: Optional[str] = None
    task_id: Optional[str] = None
