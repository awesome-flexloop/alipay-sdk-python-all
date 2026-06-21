#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayBossProdAntlescenterEsignresultQueryModel(AlipayModel):
    app_name: Optional[str] = None
    business_unique_id: Optional[str] = None
    seal_request_id: Optional[str] = None
