#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.MultiCurrencyMoneyOpenApi import MultiCurrencyMoneyOpenApi
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class IitBizDetailBillDetailOpenApiDTO(AlipayModel):
    actual_amount: Optional[MultiCurrencyMoneyOpenApi] = None
    bill_amt: Optional[MultiCurrencyMoneyOpenApi] = None
    birthday: Optional[str] = None
    biz_id: Optional[str] = None
    biz_scene_code: Optional[str] = None
    city_main_const_tax_amount: Optional[MultiCurrencyMoneyOpenApi] = None
    contact: Optional[str] = None
    country: Optional[str] = None
    disability_cert_no: Optional[str] = None
    edu_surcharge_amount: Optional[MultiCurrencyMoneyOpenApi] = None
    gender: Optional[str] = None
    id: Optional[str] = None
    idempotent_id: Optional[str] = None
    iit_amount: Optional[MultiCurrencyMoneyOpenApi] = None
    iit_project: Optional[str] = None
    inst_id: Optional[str] = None
    local_edu_surcharge_amount: Optional[MultiCurrencyMoneyOpenApi] = None
    period: Optional[str] = None
    tax_base_type: Optional[str] = None
    taxpayer_cert_no: Optional[str] = None
    taxpayer_cert_type: Optional[str] = None
    taxpayer_name: Optional[str] = None
    total_tax_amount: Optional[MultiCurrencyMoneyOpenApi] = None
    user_is_disability: Optional[str] = None
    vat_amount: Optional[MultiCurrencyMoneyOpenApi] = None
