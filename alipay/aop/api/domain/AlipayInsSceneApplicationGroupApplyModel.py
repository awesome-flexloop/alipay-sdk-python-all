#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.InsAddressee import InsAddressee
from alipay.aop.api.domain.InsApplication import InsApplication
from alipay.aop.api.domain.InsCoupon import InsCoupon
from alipay.aop.api.domain.InsPerson import InsPerson
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayInsSceneApplicationGroupApplyModel(AlipayModel):
    addressee: Optional[InsAddressee] = None
    applicant: Optional[InsPerson] = None
    applications: Optional[List[InsApplication]] = None
    bill_title: Optional[str] = None
    coupons: Optional[List[InsCoupon]] = None
    discount_id: Optional[str] = None
    out_biz_no: Optional[str] = None
    prod_code: Optional[str] = None
    quote_biz_id: Optional[str] = None
    source: Optional[str] = None
