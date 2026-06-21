#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.TaskRuleConfig import TaskRuleConfig
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayCommerceTaskEventCreateModel(AlipayModel):
    event_list: Optional[str] = None
    out_biz_no: Optional[str] = None
    rule_config: Optional[TaskRuleConfig] = None
    template_id: Optional[str] = None
