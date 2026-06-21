#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class CreativeStyle(AlipayModel):
    id: Optional[str] = None
    mock_img: Optional[str] = None
    pic_template_id: Optional[str] = None
