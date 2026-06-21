#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.ViewColumnInfoModel import ViewColumnInfoModel
from alipay.aop.api.domain.ViewStyleInfoModel import ViewStyleInfoModel
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class MemberLevelModel(AlipayModel):
    code: Optional[str] = None
    icon_img: Optional[str] = None
    level: Optional[str] = None
    name: Optional[str] = None
    view_column_infos: Optional[List[ViewColumnInfoModel]] = None
    view_style_info: Optional[ViewStyleInfoModel] = None
