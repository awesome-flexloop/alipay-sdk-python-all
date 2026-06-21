#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.CreativeDesignRelationStyle import CreativeDesignRelationStyle
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class CreativeDesignInfo(AlipayModel):
    creative_design_relation_style_list: Optional[List[CreativeDesignRelationStyle]] = None
    design_id: Optional[str] = None
    mock_img: Optional[str] = None
