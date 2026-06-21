#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayCommerceTransportEtcenterpriseInvoicetitleModifyModel(AlipayModel):
    apply_id: Optional[str] = None
    buyer_addr: Optional[str] = None
    buyer_bank: Optional[str] = None
    buyer_bank_account: Optional[str] = None
    buyer_name: Optional[str] = None
    buyer_tax_num: Optional[str] = None
    buyer_tel: Optional[str] = None
    corp_id: Optional[str] = None
    email: Optional[str] = None
    open_id: Optional[str] = None
    title_type: Optional[str] = None
    user_id: Optional[str] = None
