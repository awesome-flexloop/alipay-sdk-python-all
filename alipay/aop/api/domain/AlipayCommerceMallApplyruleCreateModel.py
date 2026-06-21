#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.RuleExpireTime import RuleExpireTime
from alipay.aop.api.domain.RuleLimitCreateParams import RuleLimitCreateParams
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayCommerceMallApplyruleCreateModel(AlipayModel):
    mall_id: Optional[str] = None
    rule_expire_time: Optional[RuleExpireTime] = None
    rule_limit_params: Optional[RuleLimitCreateParams] = None
    rule_name: Optional[str] = None
    rule_scene: Optional[str] = None
