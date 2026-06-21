#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.AvatarMultiPageConfig import AvatarMultiPageConfig
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayIserviceItaskAvatarGentaskSyncModel(AlipayModel):
    location: Optional[str] = None
    multi_page_config: Optional[List[AvatarMultiPageConfig]] = None
    need_water_mark: Optional[str] = None
    ori_text: Optional[str] = None
    ori_text_list: Optional[str] = None
    project_id: Optional[str] = None
    resolution: Optional[str] = None
    sub_title: Optional[str] = None
    template_apply_all_page: Optional[str] = None
    template_id: Optional[str] = None
    tenant_code: Optional[str] = None
    video_name: Optional[str] = None
    video_type: Optional[str] = None
