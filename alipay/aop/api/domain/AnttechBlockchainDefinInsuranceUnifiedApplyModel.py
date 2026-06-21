#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AnttechBlockchainDefinInsuranceUnifiedApplyModel(AlipayModel):
    additional_item: Optional[str] = None
    apply_card_code: Optional[str] = None
    apply_card_type: Optional[str] = None
    apply_name: Optional[str] = None
    defin_business_code: Optional[str] = None
    defin_platform_access_type: Optional[str] = None
    insure_end_date: Optional[str] = None
    insure_start_date: Optional[str] = None
    insured_card_code: Optional[str] = None
    insured_card_type: Optional[str] = None
    insured_name: Optional[str] = None
    main_item_code: Optional[str] = None
    main_item_content: Optional[str] = None
    platform_code: Optional[str] = None
    premium: Optional[str] = None
    product_code: Optional[str] = None
    rate: Optional[str] = None
    request_no: Optional[str] = None
    special: Optional[str] = None
    subject_information: Optional[str] = None
