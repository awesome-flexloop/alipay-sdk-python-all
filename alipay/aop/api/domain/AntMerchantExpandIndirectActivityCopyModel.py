#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AntMerchantExpandIndirectActivityCopyModel(AlipayModel):
    copy_contents: Optional[str] = None
    source_smid: Optional[str] = None
    target_smid: Optional[str] = None
