#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class RentBillRoyaltyDto(AlipayModel):
    actual_royalty_buyout_interest_price: Optional[str] = None
    actual_royalty_buyout_price: Optional[str] = None
    actual_royalty_buyout_principal_price: Optional[str] = None
    actual_royalty_interest_price: Optional[str] = None
    actual_royalty_price: Optional[str] = None
    actual_royalty_principal_price: Optional[str] = None
    actual_royalty_rent_interest_price: Optional[str] = None
    actual_royalty_rent_price: Optional[str] = None
    actual_royalty_rent_principal_price: Optional[str] = None
    current_buyout_price: Optional[str] = None
    key_royalty_installment_no: Optional[str] = None
    period: Optional[str] = None
    royalty_id: Optional[str] = None
    royalty_status: Optional[str] = None
    stage: Optional[str] = None
    type: Optional[str] = None
