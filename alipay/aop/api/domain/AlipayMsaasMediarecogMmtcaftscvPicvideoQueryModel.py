#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayMsaasMediarecogMmtcaftscvPicvideoQueryModel(AlipayModel):
    request_id: Optional[str] = None
    transaction_id: Optional[str] = None
    type: Optional[str] = None
    video_detail: Optional[str] = None
