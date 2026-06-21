#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.Banner import Banner
from alipay.aop.api.domain.DataCount import DataCount
from alipay.aop.api.domain.SubTabFilterConfig import SubTabFilterConfig
from alipay.aop.api.domain.TabFilterTag import TabFilterTag
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class TabFilterConfig(AlipayModel):
    background_img: Optional[str] = None
    banner: Optional[Banner] = None
    data_count: Optional[DataCount] = None
    min_version_code: Optional[str] = None
    rank_data_type: Optional[str] = None
    sub_tab_list: Optional[List[SubTabFilterConfig]] = None
    sub_tab_list_v2: Optional[List[SubTabFilterConfig]] = None
    tag: Optional[TabFilterTag] = None
    title: Optional[str] = None
