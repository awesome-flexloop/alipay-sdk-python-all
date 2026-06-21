#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.TextLinkVO import TextLinkVO
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class ImageTextMsgVO(AlipayModel):
    desc: Optional[str] = None
    image: Optional[str] = None
    image_id: Optional[str] = None
    image_url: Optional[str] = None
    text_link_list: Optional[List[TextLinkVO]] = None
    title: Optional[str] = None
    url: Optional[str] = None
