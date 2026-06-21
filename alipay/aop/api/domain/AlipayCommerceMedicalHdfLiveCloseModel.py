#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayCommerceMedicalHdfLiveCloseModel(AlipayModel):
    alipay_live_id: Optional[str] = None
    live_prepare_type: Optional[str] = None
    out_doc_id: Optional[str] = None
    out_live_id: Optional[str] = None
