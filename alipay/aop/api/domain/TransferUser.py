#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.TransferAddressInfo import TransferAddressInfo
from alipay.aop.api.domain.TransferCredential import TransferCredential
from alipay.aop.api.domain.TransferUserName import TransferUserName
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class TransferUser(AlipayModel):
    birth_date: Optional[str] = None
    credential: Optional[TransferCredential] = None
    gender: Optional[str] = None
    nationality: Optional[str] = None
    user_address: Optional[TransferAddressInfo] = None
    user_email: Optional[str] = None
    user_id: Optional[str] = None
    user_name: Optional[TransferUserName] = None
    user_phone_no: Optional[str] = None
