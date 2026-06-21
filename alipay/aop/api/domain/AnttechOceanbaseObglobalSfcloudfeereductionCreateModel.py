#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.SaleForceCompetitorDTO import SaleForceCompetitorDTO
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AnttechOceanbaseObglobalSfcloudfeereductionCreateModel(AlipayModel):
    apply_reason: Optional[str] = None
    bd_work_no: Optional[str] = None
    comment: Optional[str] = None
    competitor_list: Optional[List[SaleForceCompetitorDTO]] = None
    coupon_end_time: Optional[str] = None
    coupon_name: Optional[str] = None
    coupon_start_time: Optional[str] = None
    coupon_validity_type: Optional[str] = None
    cumulative_arr: Optional[str] = None
    denomination: Optional[str] = None
    leads_code: Optional[str] = None
    ob_passport_id: Optional[str] = None
    pain_spot_list: Optional[str] = None
    reduction_reason: Optional[str] = None
    region: Optional[str] = None
    sales_force_id: Optional[str] = None
    third_party_passport_id: Optional[str] = None
    time_value: Optional[str] = None
