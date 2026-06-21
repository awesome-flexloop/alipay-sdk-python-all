#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.SignContentParams import SignContentParams
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayCommerceCommonAgreementSignModel(AlipayModel):
    agreement_code: Optional[str] = None
    biz_date: Optional[str] = None
    open_id: Optional[str] = None
    out_sign_no: Optional[str] = None
    sign_content: Optional[SignContentParams] = None
    user_id: Optional[str] = None
