#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayCommerceMedicalHdfLiveSyncModel(AlipayModel):
    alipay_public_id: Optional[str] = None
    live_stream_url: Optional[str] = None
    out_doc_app_url: Optional[str] = None
    out_doc_id: Optional[str] = None
    out_doc_live_id: Optional[str] = None
    out_name: Optional[str] = None
    out_prepare_id: Optional[str] = None
