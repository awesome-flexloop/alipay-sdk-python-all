#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.KbAdvertContentCodec import KbAdvertContentCodec
from alipay.aop.api.domain.KbAdvertContentPassword import KbAdvertContentPassword
from alipay.aop.api.domain.KbAdvertContentShareCode import KbAdvertContentShareCode
from alipay.aop.api.domain.KbAdvertContentShortLink import KbAdvertContentShortLink
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class KbAdvertAdvContentResponse(AlipayModel):
    content_codec: Optional[KbAdvertContentCodec] = None
    content_password: Optional[KbAdvertContentPassword] = None
    content_share_code: Optional[List[KbAdvertContentShareCode]] = None
    content_short_link: Optional[KbAdvertContentShortLink] = None
    content_type: Optional[str] = None
