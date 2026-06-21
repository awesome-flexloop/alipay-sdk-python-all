#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.FileInfoDTO import FileInfoDTO
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class CrowdBaseInfoDTO(AlipayModel):
    crowd_name: Optional[str] = None
    file_info_dto: Optional[FileInfoDTO] = None
    scene_code: Optional[str] = None
    source_type: Optional[str] = None
