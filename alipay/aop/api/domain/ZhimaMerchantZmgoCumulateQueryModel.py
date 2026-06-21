#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class ZhimaMerchantZmgoCumulateQueryModel(AlipayModel):
    agreement_id: Optional[str] = None
    need_detail: Optional[str] = None
    open_id: Optional[str] = None
    page_no: Optional[str] = None
    page_size: Optional[str] = None
    provider_pid: Optional[str] = None
    user_id: Optional[str] = None
