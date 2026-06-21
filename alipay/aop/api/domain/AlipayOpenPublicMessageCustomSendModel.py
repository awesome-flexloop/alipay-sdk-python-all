#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.Article import Article
from alipay.aop.api.domain.Text import Text
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayOpenPublicMessageCustomSendModel(AlipayModel):
    articles: Optional[List[Article]] = None
    chat: Optional[str] = None
    event_type: Optional[str] = None
    msg_type: Optional[str] = None
    open_id: Optional[str] = None
    text: Optional[Text] = None
    to_user_id: Optional[str] = None
