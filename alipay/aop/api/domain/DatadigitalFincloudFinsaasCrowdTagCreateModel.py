#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.TagRuleCrowdDTO import TagRuleCrowdDTO
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class DatadigitalFincloudFinsaasCrowdTagCreateModel(AlipayModel):
    operator_id: Optional[str] = None
    operator_name: Optional[str] = None
    organization: Optional[str] = None
    tag_rule_crowd_dto: Optional[TagRuleCrowdDTO] = None
    tenant_code: Optional[str] = None
