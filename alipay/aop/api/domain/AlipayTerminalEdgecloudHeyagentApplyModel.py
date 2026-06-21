#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayTerminalEdgecloudHeyagentApplyModel(AlipayModel):
    application_id: Optional[str] = None
    biz_code: Optional[str] = None
    boot_type: Optional[str] = None
    open_id: Optional[str] = None
    uid: Optional[str] = None
