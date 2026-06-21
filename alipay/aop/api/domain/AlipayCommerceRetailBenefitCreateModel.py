#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayCommerceRetailBenefitCreateModel(AlipayModel):
    activity_name: Optional[str] = None
    activity_rule: Optional[str] = None
    activity_scope_list: Optional[str] = None
    activity_source: Optional[str] = None
    activity_type: Optional[str] = None
    brand_logo_image: Optional[str] = None
    brand_name: Optional[str] = None
    en_info: Optional[str] = None
    end_time: Optional[str] = None
    operator: Optional[str] = None
    out_biz_id: Optional[str] = None
    priority: Optional[str] = None
    prize_infos: Optional[str] = None
    start_time: Optional[str] = None
