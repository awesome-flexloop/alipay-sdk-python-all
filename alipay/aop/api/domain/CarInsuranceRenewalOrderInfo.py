#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class CarInsuranceRenewalOrderInfo(AlipayModel):
    city_code: Optional[str] = None
    commercial_insurance_amount: Optional[str] = None
    compulsory_insurance_amount: Optional[str] = None
    energy_type: Optional[str] = None
    engine_no: Optional[str] = None
    insurance_company_name: Optional[str] = None
    order_amount: Optional[str] = None
    policy_no: Optional[str] = None
    promotion_store_id: Optional[str] = None
    promotion_store_name: Optional[str] = None
    register_date: Optional[str] = None
    uscc: Optional[str] = None
    use_type: Optional[str] = None
    veh_model_name: Optional[str] = None
    veh_owner_id_card_no: Optional[str] = None
    veh_owner_name: Optional[str] = None
    veh_owner_phone: Optional[str] = None
    vi_number: Optional[str] = None
    vin: Optional[str] = None
