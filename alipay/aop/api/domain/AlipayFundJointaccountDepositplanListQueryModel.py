#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayFundJointaccountDepositplanListQueryModel(AlipayModel):
    account_id: Optional[str] = None
    agreement_no: Optional[str] = None
    biz_scene: Optional[str] = None
    channel: Optional[str] = None
    identity: Optional[str] = None
    identity_type: Optional[str] = None
    open_id: Optional[str] = None
    out_biz_no_list: Optional[str] = None
    product_code: Optional[str] = None
    query_mode: Optional[str] = None
