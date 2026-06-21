#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayFundJointaccountRelationQueryModel(AlipayModel):
    account_id: Optional[str] = None
    biz_scene: Optional[str] = None
    out_biz_no: Optional[str] = None
    product_code: Optional[str] = None
    query_payment: Optional[str] = None
    relation_id: Optional[str] = None
    request_open_id: Optional[str] = None
    request_user_id: Optional[str] = None
    request_user_type: Optional[str] = None
