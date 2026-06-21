#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.PublicMessageBody import PublicMessageBody
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayOpenPublicMessagePreviewSendModel(AlipayModel):
    logon_ids: Optional[str] = None
    msg_body: Optional[PublicMessageBody] = None
