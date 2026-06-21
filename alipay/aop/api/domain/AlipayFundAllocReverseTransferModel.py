#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.CertificationForm import CertificationForm
from alipay.aop.api.domain.ParticipantPartyForm import ParticipantPartyForm
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayFundAllocReverseTransferModel(AlipayModel):
    agreement_no: Optional[str] = None
    amount: Optional[str] = None
    biz_scene: Optional[str] = None
    certification: Optional[CertificationForm] = None
    order_title: Optional[str] = None
    out_biz_no: Optional[str] = None
    payer: Optional[ParticipantPartyForm] = None
    product_code: Optional[str] = None
    remark: Optional[str] = None
