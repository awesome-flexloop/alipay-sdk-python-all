#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.TagRuleGroupDTO import TagRuleGroupDTO
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class DatadigitalFincloudFinsaasTagcrowdCountQueryModel(AlipayModel):
    rules: Optional[List[TagRuleGroupDTO]] = None
    scene_code: Optional[str] = None
