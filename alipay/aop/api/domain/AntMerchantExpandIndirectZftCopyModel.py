#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AntMerchantExpandIndirectZftCopyModel(AlipayModel):
    pid_new: Optional[str] = None
    smid_old: Optional[str] = None
