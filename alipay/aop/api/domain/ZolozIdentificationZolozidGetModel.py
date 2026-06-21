#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class ZolozIdentificationZolozidGetModel(AlipayModel):
    action: Optional[str] = None
    biz_id: Optional[str] = None
    extern_params: Optional[str] = None
    zcif_params: Optional[str] = None
