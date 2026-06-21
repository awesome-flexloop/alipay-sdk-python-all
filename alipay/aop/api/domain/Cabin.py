#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.Discount import Discount
from alipay.aop.api.domain.LuggagePolicy import LuggagePolicy
from alipay.aop.api.domain.Policy import Policy
from alipay.aop.api.domain.ReimbursementPolicy import ReimbursementPolicy
from alipay.aop.api.domain.SaleControl import SaleControl
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class Cabin(AlipayModel):
    adult_discount_price: Optional[str] = None
    adult_price: Optional[str] = None
    cabin_code: Optional[str] = None
    cabin_discount: Optional[str] = None
    cabin_name: Optional[str] = None
    child_price: Optional[str] = None
    discount_list: Optional[List[Discount]] = None
    discount_tag: Optional[str] = None
    fuel_cost: Optional[str] = None
    infant_price: Optional[str] = None
    infrastructure_cost: Optional[str] = None
    link_url: Optional[str] = None
    luggage_policies: Optional[List[LuggagePolicy]] = None
    meal: Optional[str] = None
    rebook_policies: Optional[List[Policy]] = None
    refund_policies: Optional[List[Policy]] = None
    reimbursement_policies: Optional[List[ReimbursementPolicy]] = None
    sale_controls: Optional[List[SaleControl]] = None
    ticket_count: Optional[str] = None
