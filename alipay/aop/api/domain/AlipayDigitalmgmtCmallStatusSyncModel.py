#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayDigitalmgmtCmallStatusSyncModel(AlipayModel):
    goods_data_source: Optional[str] = None
    goods_source_value: Optional[str] = None
    status: Optional[str] = None
