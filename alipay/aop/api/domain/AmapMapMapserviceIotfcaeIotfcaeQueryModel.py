#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AmapMapMapserviceIotfcaeIotfcaeQueryModel(AlipayModel):
    cert_no: Optional[str] = None
    client_version: Optional[str] = None
    skin_id_list: Optional[str] = None
    tips_collect_rate: Optional[str] = None
    user_id: Optional[str] = None
