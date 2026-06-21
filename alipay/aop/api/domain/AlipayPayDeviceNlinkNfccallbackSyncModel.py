#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayPayDeviceNlinkNfccallbackSyncModel(AlipayModel):
    biz_code: Optional[str] = None
    biz_user_id: Optional[str] = None
    nfc_callback_content: Optional[str] = None
    ntoken: Optional[str] = None
    sub_biz_code: Optional[str] = None
