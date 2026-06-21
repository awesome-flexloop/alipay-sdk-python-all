#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayBossProdAlcagmprodAgreementUnsignModel(AlipayModel):
    agreement_id_list: Optional[str] = None
    cancel_date: Optional[str] = None
    open_id: Optional[str] = None
    out_sign_no: Optional[str] = None
    product_cd: Optional[str] = None
    request_from: Optional[str] = None
    request_no: Optional[str] = None
    user_id: Optional[str] = None
