#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.LogicalRuleGroupDTO import LogicalRuleGroupDTO
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class LogicalRuleCrowdDTO(AlipayModel):
    crowd_name: Optional[str] = None
    crowd_scene: Optional[str] = None
    export_to_gotone: Optional[str] = None
    gmt_expired_time: Optional[str] = None
    rules: Optional[List[LogicalRuleGroupDTO]] = None
    schedule_time: Optional[str] = None
    schedule_type: Optional[str] = None
    source_type: Optional[str] = None
