#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.VoucherMiniAppSendGuideInfo import VoucherMiniAppSendGuideInfo
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class VoucherSendGuideInfo(AlipayModel):
    mini_app_send_guide_info: Optional[VoucherMiniAppSendGuideInfo] = None
    send_guide_mode: Optional[str] = None
