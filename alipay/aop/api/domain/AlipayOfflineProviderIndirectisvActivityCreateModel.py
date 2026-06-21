#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.IndirectIsvTerminalInfo import IndirectIsvTerminalInfo
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayOfflineProviderIndirectisvActivityCreateModel(AlipayModel):
    ext_info: Optional[str] = None
    indirect_isv_terminal_info: Optional[List[IndirectIsvTerminalInfo]] = None
    merchant_id: Optional[str] = None
