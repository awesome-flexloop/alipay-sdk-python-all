#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.SecondaryPartnerInfo import SecondaryPartnerInfo
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayFundExpandindirectCreateModel(AlipayModel):
    biz_scene: Optional[str] = None
    biz_type: Optional[str] = None
    original_order_id: Optional[str] = None
    out_biz_no: Optional[str] = None
    product_code: Optional[str] = None
    scene_code: Optional[str] = None
    scene_directions: Optional[str] = None
    scene_image: Optional[str] = None
    scene_qualification_image: Optional[str] = None
    secondary_partner_info: Optional[SecondaryPartnerInfo] = None
    sites: Optional[str] = None
