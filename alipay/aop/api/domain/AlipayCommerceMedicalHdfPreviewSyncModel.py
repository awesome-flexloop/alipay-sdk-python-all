#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayCommerceMedicalHdfPreviewSyncModel(AlipayModel):
    alipay_public_id: Optional[str] = None
    out_action: Optional[str] = None
    out_cover_img: Optional[str] = None
    out_doc_app_url: Optional[str] = None
    out_doc_id: Optional[str] = None
    out_live_time: Optional[str] = None
    out_prepare_id: Optional[str] = None
    out_title: Optional[str] = None
