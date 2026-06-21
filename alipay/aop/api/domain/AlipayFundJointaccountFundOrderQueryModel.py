#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayFundJointaccountFundOrderQueryModel(AlipayModel):
    account_id: Optional[str] = None
    agreement_no: Optional[str] = None
    biz_scene: Optional[str] = None
    biz_trans_id: Optional[str] = None
    channel: Optional[str] = None
    open_id: Optional[str] = None
    operate_type: Optional[str] = None
    out_biz_no: Optional[str] = None
    product_code: Optional[str] = None
    request_uid: Optional[str] = None
