#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayInsKocshorturlGenerateModel(AlipayModel):
    inst_code: Optional[str] = None
    koc_uid: Optional[str] = None
    open_id: Optional[str] = None
    request_id: Optional[str] = None
