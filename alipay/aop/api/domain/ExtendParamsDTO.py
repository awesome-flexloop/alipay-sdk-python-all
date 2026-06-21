#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class ExtendParamsDTO(AlipayModel):
    card_type: Optional[str] = None
    hb_fq_num: Optional[str] = None
    hb_fq_seller_percent: Optional[str] = None
    industry_reflux_info: Optional[str] = None
    specified_seller_name: Optional[str] = None
    sys_service_provider_id: Optional[str] = None
