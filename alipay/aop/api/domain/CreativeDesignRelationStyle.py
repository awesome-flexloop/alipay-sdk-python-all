#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class CreativeDesignRelationStyle(AlipayModel):
    pic_template_id: Optional[str] = None
    style_design_relation_mock_img: Optional[str] = None
    style_id: Optional[str] = None
    style_mock_img: Optional[str] = None
