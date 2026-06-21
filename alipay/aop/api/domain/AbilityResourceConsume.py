#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.AbilityResourceBizMark import AbilityResourceBizMark
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AbilityResourceConsume(AlipayModel):
    ability_resource_biz_mark: Optional[List[AbilityResourceBizMark]] = None
    consume_code: Optional[str] = None
    end_time: Optional[str] = None
    m_app_id: Optional[str] = None
    record_val: Optional[str] = None
    start_time: Optional[str] = None
