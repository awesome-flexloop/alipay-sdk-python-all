#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayCommerceFundBindModifyModel(AlipayModel):
    agreement_no: Optional[str] = None
    expire_time: Optional[str] = None
    out_bind_no: Optional[str] = None
    redirect_url: Optional[str] = None
