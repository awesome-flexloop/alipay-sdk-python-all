#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayCommerceRetailBenefitmaterialCreateModel(AlipayModel):
    activity_material_feeds_url: Optional[str] = None
    activity_material_type: Optional[str] = None
    activity_material_url: Optional[str] = None
    activity_name: Optional[str] = None
    activity_rule: Optional[str] = None
    activity_type: Optional[str] = None
    advertised_activity_id: Optional[str] = None
    brand_name: Optional[str] = None
    en_info: Optional[str] = None
    end_time: Optional[str] = None
    material_source: Optional[str] = None
    operator: Optional[str] = None
    out_biz_id: Optional[str] = None
    priority: Optional[str] = None
    start_time: Optional[str] = None
    url: Optional[str] = None
    url_type: Optional[str] = None
