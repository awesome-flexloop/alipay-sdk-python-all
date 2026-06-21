#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.AddServicesInfo import AddServicesInfo
from alipay.aop.api.domain.PlatformDrugInfo import PlatformDrugInfo
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayCommerceMedicalIndustrydataDrugorderSyncModel(AlipayModel):
    add_services: Optional[List[AddServicesInfo]] = None
    alipay_open_id: Optional[str] = None
    alipay_order_id: Optional[str] = None
    alipay_prescription_id: Optional[str] = None
    alipay_user_id: Optional[str] = None
    comments: Optional[str] = None
    drug_list: Optional[List[PlatformDrugInfo]] = None
    drug_order_create_time: Optional[str] = None
    drug_order_pay_time: Optional[str] = None
    drug_order_price: Optional[str] = None
    drug_order_price_real: Optional[str] = None
    drug_order_source: Optional[str] = None
    drug_order_status: Optional[str] = None
    merchant_user_id: Optional[str] = None
    out_drug_order_id: Optional[str] = None
    out_drug_order_url: Optional[str] = None
    out_order_id: Optional[str] = None
    out_prescription_id: Optional[str] = None
    pharmacy_id: Optional[str] = None
    pharmacy_name: Optional[str] = None
    platform_code: Optional[str] = None
    receiver_address: Optional[str] = None
    receiver_name: Optional[str] = None
    receiver_phone: Optional[str] = None
