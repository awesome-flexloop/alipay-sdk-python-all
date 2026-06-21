#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.TaskRightsRuleDynamicAwardConfigDto import TaskRightsRuleDynamicAwardConfigDto
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class TaskRightsRuleDto(AlipayModel):
    base_award_count: Optional[str] = None
    dynamic_award_config: Optional[TaskRightsRuleDynamicAwardConfigDto] = None
    rights_id: Optional[str] = None
    rights_name: Optional[str] = None
    rule_desc: Optional[str] = None
    rule_name: Optional[str] = None
    rule_type: Optional[str] = None
