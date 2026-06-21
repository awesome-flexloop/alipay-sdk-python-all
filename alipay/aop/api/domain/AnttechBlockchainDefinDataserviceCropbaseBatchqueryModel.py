#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AnttechBlockchainDefinDataserviceCropbaseBatchqueryModel(AlipayModel):
    crop_code: Optional[str] = None
    growth_strength: Optional[str] = None
    is_certain_risk: Optional[str] = None
    is_growth_warn: Optional[str] = None
    is_harvested: Optional[str] = None
    is_high_temperature_risk: Optional[str] = None
    is_low_temperature_risk: Optional[str] = None
    is_rainstorm_risk: Optional[str] = None
    is_soil_moisture_risk: Optional[str] = None
    need_crop_only: Optional[str] = None
    page_no: Optional[str] = None
    page_size: Optional[str] = None
    region_codes: Optional[str] = None
    region_group_code: Optional[str] = None
