#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class GiftTemplateBaseInfo(AlipayModel):
    card_image_url: Optional[str] = None
    link_show_memo: Optional[str] = None
    link_to_get: Optional[str] = None
    memo: Optional[str] = None
    name: Optional[str] = None
    share_desc: Optional[str] = None
    share_title: Optional[str] = None
    share_url: Optional[str] = None
    template_form_thumbnail_url: Optional[str] = None
    template_thumbnail: Optional[str] = None
