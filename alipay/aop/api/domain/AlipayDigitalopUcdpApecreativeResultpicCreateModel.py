#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.ItemDesignTextInfo import ItemDesignTextInfo
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayDigitalopUcdpApecreativeResultpicCreateModel(AlipayModel):
    creative_item_design_text_list: Optional[List[ItemDesignTextInfo]] = None
    description: Optional[str] = None
    group_id: Optional[str] = None
    height: Optional[str] = None
    project_id: Optional[str] = None
    style_id_list: Optional[str] = None
    width: Optional[str] = None
