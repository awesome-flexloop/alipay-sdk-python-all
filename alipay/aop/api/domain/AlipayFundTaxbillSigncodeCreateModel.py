#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayFundTaxbillSigncodeCreateModel(AlipayModel):
    back_url: Optional[str] = None
    biz_scene: Optional[str] = None
    contractor_code: Optional[str] = None
    employee_alipay_logon_id: Optional[str] = None
    employee_id_card_no: Optional[str] = None
    employee_name: Optional[str] = None
    employer_code: Optional[str] = None
    identification_in_belonging_employer: Optional[str] = None
    identity: Optional[str] = None
    identity_type: Optional[str] = None
    out_biz_no: Optional[str] = None
    product_code: Optional[str] = None
    sign_code_type: Optional[str] = None
    solution_code: Optional[str] = None
    tax_optimization_mode: Optional[str] = None
