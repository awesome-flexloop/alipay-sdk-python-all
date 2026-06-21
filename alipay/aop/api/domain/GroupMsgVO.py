#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.ImageTextMsgVO import ImageTextMsgVO
from alipay.aop.api.domain.TinyAppMsgVO import TinyAppMsgVO
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class GroupMsgVO(AlipayModel):
    image_text_msg_content: Optional[ImageTextMsgVO] = None
    msg_type: Optional[str] = None
    tiny_app_msg_content: Optional[TinyAppMsgVO] = None
