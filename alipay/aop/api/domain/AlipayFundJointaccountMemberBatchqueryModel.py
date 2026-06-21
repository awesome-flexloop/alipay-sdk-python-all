#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayFundJointaccountMemberBatchqueryModel(AlipayModel):
    account_id: Optional[str] = None
    agreement_no: Optional[str] = None
    biz_scene: Optional[str] = None
    identity: Optional[str] = None
    identity_type: Optional[str] = None
    last_open_id: Optional[str] = None
    last_user_id: Optional[str] = None
    page_num: Optional[str] = None
    page_size: Optional[str] = None
    product_code: Optional[str] = None
