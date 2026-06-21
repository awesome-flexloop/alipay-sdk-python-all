#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayFundJointaccountPageAuthModel(AlipayModel):
    account_id: Optional[str] = None
    agreement_no: Optional[str] = None
    biz_scene: Optional[str] = None
    channel: Optional[str] = None
    identity: Optional[str] = None
    identity_type: Optional[str] = None
    invitee_id: Optional[str] = None
    invitee_open_id: Optional[str] = None
    open_id: Optional[str] = None
    page: Optional[str] = None
    product_code: Optional[str] = None
    relation_id: Optional[str] = None
