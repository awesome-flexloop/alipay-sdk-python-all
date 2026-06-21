#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.Lockaccountsync import Lockaccountsync
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class MybankCreditSupplychainWfLockaccountsyncQueryModel(AlipayModel):
    lockaccountsyncs: Optional[List[Lockaccountsync]] = None
    requestid: Optional[str] = None
