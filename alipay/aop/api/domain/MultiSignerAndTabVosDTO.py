#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.SealTabsVO import SealTabsVO
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class MultiSignerAndTabVosDTO(AlipayModel):
    auto: Optional[str] = None
    email_body: Optional[str] = None
    email_subject: Optional[str] = None
    need_emai_notice: Optional[str] = None
    order: Optional[str] = None
    recipient_id: Optional[str] = None
    side: Optional[str] = None
    signer_email: Optional[str] = None
    signer_name: Optional[str] = None
    signer_num: Optional[str] = None
    supported_language: Optional[str] = None
    tabs: Optional[List[SealTabsVO]] = None
