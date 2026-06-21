#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.Article import Article
from alipay.aop.api.domain.Image import Image
from alipay.aop.api.domain.Text import Text
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayOpenPublicMessageGroupSendModel(AlipayModel):
    articles: Optional[List[Article]] = None
    group_id: Optional[str] = None
    image: Optional[Image] = None
    msg_type: Optional[str] = None
    text: Optional[Text] = None
