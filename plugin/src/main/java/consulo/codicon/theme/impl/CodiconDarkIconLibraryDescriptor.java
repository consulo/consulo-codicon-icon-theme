/*
 * Copyright 2013-2026 consulo.io
 *
 * Licensed under the Apache License, Version 2.0 (the "License");
 * you may not use this file except in compliance with the License.
 * You may obtain a copy of the License at
 *
 * http://www.apache.org/licenses/LICENSE-2.0
 *
 * Unless required by applicable law or agreed to in writing, software
 * distributed under the License is distributed on an "AS IS" BASIS,
 * WITHOUT WARRANTIES OR CONDITIONS OF ANY KIND, either express or implied.
 * See the License for the specific language governing permissions and
 * limitations under the License.
 */
package consulo.codicon.theme.impl;

import consulo.localize.LocalizeValue;
import consulo.ui.image.IconLibraryDescriptor;
import consulo.ui.image.IconLibraryManager;

/**
 * The Codicons of Visual Studio Code over the dark icons of Consulo: an icon with a true equivalent among the Codicons
 * is drawn as that Codicon, every other one as the Consulo icon.
 *
 * @author VISTALL
 * @since 2026-12-04
 */
public class CodiconDarkIconLibraryDescriptor implements IconLibraryDescriptor {
    public static final String ID = "codicon_dark";

    @Override
    public String getLibraryId() {
        return ID;
    }

    @Override
    public String getBaseLibraryId() {
        return IconLibraryManager.DARK_LIBRARY_ID;
    }

    @Override
    public LocalizeValue getName() {
        return LocalizeValue.localizeTODO("Codicons Dark");
    }

    @Override
    public boolean isDark() {
        return true;
    }

    @Override
    public String getInverseLibraryId() {
        return "codicon_light";
    }
}
